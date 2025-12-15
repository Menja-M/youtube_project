import toast, { Toaster } from 'react-hot-toast';


export default function App(){
    const handleClick = ()=>{
        toast.success("Vous avez cliqué le bouton")
    }
    return (
        <div>
            <Toaster position='top-center'/>
            <button 
            onClick={handleClick}
            
            >
                
                Clique moi!
            </button>
        </div>
    )
}